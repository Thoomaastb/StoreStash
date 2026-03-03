import { db } from '$lib/server/db';
import { products } from '$lib/server/db/schema';

export const load = async () => {
    // Holt alle Produkte aus der Datenbank
    const allProducts = await db.select().from(products);
    
    // Gibt die Daten an das Frontend weiter
    return { 
        products: allProducts 
    };
};