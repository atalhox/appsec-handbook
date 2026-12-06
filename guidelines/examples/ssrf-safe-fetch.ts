// SSRF: busca uma URL fornecida pelo usuário sem alcançar a rede interna.
// Sem dependências externas (Node 20+). Usado em guidelines/input-validation.md, seção 6.
import { lookup as dnsLookup, type LookupAddress } from "node:dns";
import https from "node:https";
import { BlockList, isIP, type LookupFunction } from "node:net";

// Faixas que nunca devem ser alcançadas a partir de uma URL do usuário.
const blocked = new BlockList();
for (const [net, prefix] of [
  ["0.0.0.0", 8], ["10.0.0.0", 8], ["100.64.0.0", 10], ["127.0.0.0", 8],
  ["169.254.0.0", 16], // link-local, inclui o metadata da nuvem (169.254.169.254)
  ["172.16.0.0", 12], ["192.0.0.0", 24], ["192.168.0.0", 16], ["198.18.0.0", 15],
  ["224.0.0.0", 4], ["240.0.0.0", 4],
] as const) blocked.addSubnet(net, prefix, "ipv4");
for (const [net, prefix] of [
  // IPv4 mapeado (::ffff:127.0.0.1) não precisa de regra: o BlockList o confere contra as faixas IPv4.
  ["::", 128], ["::1", 128],
  ["64:ff9b::", 96], ["fc00::", 7], ["fe80::", 10], ["ff00::", 8],
] as const) blocked.addSubnet(net, prefix, "ipv6");

// Allowlist de hosts: use sempre que o caso de uso permitir. Vazia = qualquer host público.
const ALLOWED_HOSTS = new Set<string>([]);
const MAX_BYTES = 5 * 1024 * 1024;

function isBlockedIp(ip: string): boolean {
  const family = isIP(ip);
  return family !== 0 && blocked.check(ip, family === 6 ? "ipv6" : "ipv4");
}

// O mesmo lookup valida o IP e é usado para conectar: não há janela para DNS rebinding.
const safeLookup: LookupFunction = (hostname, options, callback) => {
  dnsLookup(hostname, { ...options, all: true }, (err, addresses: LookupAddress[]) => {
    if (err) return callback(err, "", 0);
    const bad = addresses.length === 0 ||
      addresses.some((a) => isBlockedIp(a.address));
    if (bad) return callback(Object.assign(new Error("destino bloqueado"), { code: "EBLOCKED" }), "", 0);
    if (options.all) return callback(null, addresses);
    return callback(null, addresses[0].address, addresses[0].family);
  });
};

export function fetchUserUrl(rawUrl: string): Promise<Buffer> {
  const url = new URL(rawUrl); // lança erro em URL malformada
  if (url.protocol !== "https:" || (url.port !== "" && url.port !== "443") || url.username || url.password) {
    return Promise.reject(new Error("URL não permitida"));
  }
  // IP literal (https://169.254.169.254/) não passa pelo lookup: confira aqui.
  // O parser de URL já normaliza formas como 0x7f000001 e 2130706433 para 127.0.0.1.
  if (isBlockedIp(url.hostname.replace(/^\[|\]$/g, ""))) {
    return Promise.reject(new Error("destino bloqueado"));
  }
  if (ALLOWED_HOSTS.size > 0 && !ALLOWED_HOSTS.has(url.hostname)) {
    return Promise.reject(new Error("host não permitido"));
  }
  return new Promise((resolve, reject) => {
    const req = https.get(url, { lookup: safeLookup, timeout: 5_000 }, (res) => {
      // https.get não segue redirecionamentos; não siga sem validar o novo destino.
      if (res.statusCode !== 200) {
        res.resume();
        return reject(new Error(`resposta ${res.statusCode}`));
      }
      const chunks: Buffer[] = [];
      let size = 0;
      res.on("data", (chunk: Buffer) => {
        size += chunk.length;
        if (size > MAX_BYTES) req.destroy(new Error("resposta grande demais"));
        else chunks.push(chunk);
      });
      res.on("end", () => resolve(Buffer.concat(chunks)));
      res.on("error", reject);
    });
    req.on("timeout", () => req.destroy(new Error("timeout")));
    req.on("error", reject);
  });
}
