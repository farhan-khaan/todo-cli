import { betterAuth } from "better-auth";

export const auth = betterAuth({
  secret: process.env.AUTH_SECRET!,
  database: {
    // Your database config
  },
  jwt: {
    algorithm: "HS256",
    expiresIn: "30m", // Match backend AUTH_TOKEN_EXPIRE_MINUTES
  },
  // Other BetterAuth config
});

export type Session = typeof auth.$Infer.Session;