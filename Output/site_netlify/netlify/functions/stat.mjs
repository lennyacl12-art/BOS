// Compteur de visites anonyme. POST : ajoute 1. GET avec la clé : donne les totaux par jour.
import { getStore } from "@netlify/blobs";

const TYPES = new Set(["vue", "video", "demo"]);
const vide = (status) => new Response(null, { status });

export default async (req) => {
  const stats = getStore("stats");
  if (req.method === "POST") {
    if (req.headers.get("sec-fetch-site") !== "same-origin") return vide(403);
    if (/bot|crawl|spider|preview|headless/i.test(req.headers.get("user-agent") || "")) return vide(204);
    const type = (await req.text()).slice(0, 10);
    if (!TYPES.has(type)) return vide(400);
    const jour = new Date().toLocaleDateString("sv-SE", { timeZone: "Europe/Paris" });
    await stats.set(`${jour}/${type}/${crypto.randomUUID()}`, "1");
    return vide(204);
  }
  const cle = process.env.STATS_CLE;
  if (!cle || new URL(req.url).searchParams.get("cle") !== cle) return vide(404);
  const total = {};
  const { blobs } = await stats.list();
  for (const { key } of blobs) {
    const [jour, type] = key.split("/");
    total[jour] ??= { vue: 0, video: 0, demo: 0 };
    total[jour][type]++;
  }
  return Response.json(total, { headers: { "cache-control": "no-store" } });
};

export const config = { path: "/stat" };
