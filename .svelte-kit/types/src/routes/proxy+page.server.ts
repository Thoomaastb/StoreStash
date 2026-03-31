// @ts-nocheck
import { db } from '$lib/server/db';
import { products } from '$lib/server/db/schema';
import { fail } from '@sveltejs/kit';
import type { Actions } from './$types';

export const load = async () => {
    const allProducts = await db.select().from(products);
    return { products: allProducts };
};

export const actions = {
    default: async ({ request }: import('./$types').RequestEvent) => {
        const formData = await request.formData();
        const name = formData.get('name')?.toString();
        const minStock = parseInt(formData.get('minStock')?.toString() || '0');

        if (!name || name.length < 2) {
            return fail(400, { name, missing: true });
        }

        await db.insert(products).values({
            name,
            minStock
        });

        return { success: true };
    }
};;null as any as Actions;