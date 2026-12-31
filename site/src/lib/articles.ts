import { getCollection } from 'astro:content';

// Articles with `published: false` are drafts: never built, listed or linked.
export async function getArticles() {
  return (await getCollection('articles')).filter((a) => a.data.published !== false);
}
