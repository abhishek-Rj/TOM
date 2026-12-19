import type { Metadata } from "next";
import { Footer } from "@/components/Footer";
import { MobileNav } from "@/components/MobileNav";
import { Nav } from "@/components/Nav";
import { SariSide } from "@/components/SariSide";
import { bodyFont, logoFont, titleFont } from "./fonts";
import "./globals.css";

export const metadata: Metadata = {
  title: "Taste of Mom | Homemade snacks from Bihar",
  description: "Traditional East Indian snacks made at home by village women. Thekua, anarsa, shakarpara, laddoo and more.",
  icons: { icon: "data:," },
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="en" className={`${titleFont.variable} ${bodyFont.variable} ${logoFont.variable}`}>
      <body>
        <div className="frame">
          <SariSide />
          <div className="column">
            <Nav />
            <MobileNav />
            <main>{children}</main>
            <Footer />
          </div>
          <SariSide />
        </div>
      </body>
    </html>
  );
}
