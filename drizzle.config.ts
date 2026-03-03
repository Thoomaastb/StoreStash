import { defineConfig } from 'drizzle-kit';

export default defineConfig({
    schema: './src/lib/server/db/schema.ts',
    out: './drizzle',
    dialect: 'postgresql',
    dbCredentials: {
        url: process.env.STORESTASH_DATABASE_URL || 'postgres://storestash:my_secure_password@localhost:5432/storestash'
    }
});