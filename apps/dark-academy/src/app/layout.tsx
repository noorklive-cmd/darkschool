import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "ERIN OS — Private intelligence",
  description: "Human direction. Autonomous execution.",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="pt-BR"><body>{children}</body></html>;
}
