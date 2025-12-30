/**
 * NeonDB Connection (Optional - Frontend usually doesn't need direct DB access)
 * 
 * Note: Your backend API already handles all database operations.
 * This file is here if you need direct Neon queries from Next.js Edge functions.
 */

import { neon } from '@neondatabase/serverless';

// Only use this in Server Components or API Routes
export function getNeonClient() {
  const databaseUrl = process.env.DATABASE_URL;
  
  if (!databaseUrl) {
    throw new Error('DATABASE_URL is not set');
  }
  
  return neon(databaseUrl);
}

// Example usage in a Server Component:
// const sql = getNeonClient();
// const result = await sql`SELECT * FROM task LIMIT 10`;
