import type { Metadata } from "next";
import { Geist, Kaushan_Script, Young_Serif } from "next/font/google";
import { Footer } from "@/components/Footer";
import { Nav } from "@/components/Nav";
import { SariSide } from "@/components/SariSide";
import "./globals.css";

const youngSerif = Young_Serif({ weight: "400", subsets: ["latin"], variable: "--font-young-serif" });
const geist = Geist({ subsets: ["latin", "latin-ext"], variable: "--font-geist" });
const kaushan = Kaushan_Script({ weight: "400", subsets: ["latin"], variable: "--font-kaushan" });

export const metadata: Metadata = {
  title: "Taste of Mom | Homemade snacks from Bihar",
  description: "Traditional East Indian snacks made at home by village women. Thekua, anarsa, shakarpara, laddoo and more.",
  icons: { icon: "data:," },
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="en" className={`${youngSerif.variable} ${geist.variable} ${kaushan.variable}`}>
      <body>
        <div className="frame">
          <SariSide />
          <div className="column">
            <Nav />
            <main>{children}</main>
            <Footer />
          </div>
          <SariSide />
        </div>
      </body>
    </html>
  );
}
