import { pgTable, serial, varchar, integer, timestamp } from 'drizzle-orm/pg-core';

export const products = pgTable('products', {
    id: serial('id').primaryKey(),
    name: varchar('name', { length: 255 }).notNull(),
    description: varchar('description', { length: 1024 }),
    barcode: varchar('barcode', { length: 255 }).unique(),
    minStock: integer('min_stock').default(0),
    createdAt: timestamp('created_at').defaultNow()
});