import { drizzle } from 'drizzle-orm/postgres-js';
import postgres from 'postgres';
import { env } from '$env/dynamic/private';

const client = postgres(env.STORESTASH_DATABASE_URL);
export const db = drizzle(client);