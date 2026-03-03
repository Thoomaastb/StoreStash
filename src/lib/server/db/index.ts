import { drizzle } from 'drizzle-orm/postgres-js';
import postgres from 'postgres';
import { env } from '$env/dynamic/private';

if (!env.STORESTASH_DATABASE_URL) {
    throw new Error('STORESTASH_DATABASE_URL ist nicht definiert. Bitte prüfe deine Umgebungsvariablen.');
}

const client = postgres(env.STORESTASH_DATABASE_URL);
export const db = drizzle(client);