import { Geist, Kaushan_Script, Young_Serif } from "next/font/google";

/** Headings, product names, person names and prices. */
export const titleFont = Young_Serif({
  weight: "400",
  subsets: ["latin", "latin-ext"],
  variable: "--font-title",
  fallback: ["serif"],
});

/** Body text, nav, buttons, labels and links. */
export const bodyFont = Geist({
  weight: ["400", "500", "600", "700"],
  subsets: ["latin", "latin-ext"],
  variable: "--font-body",
  fallback: ["sans-serif"],
});

/** The logo only. */
export const logoFont = Kaushan_Script({
  weight: "400",
  subsets: ["latin"],
  variable: "--font-logo",
  fallback: ["cursive"],
});
