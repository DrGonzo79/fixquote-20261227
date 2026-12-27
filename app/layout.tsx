import type {Metadata} from "next";
import "./globals.css";

export const metadata: Metadata = {title: "FixQuote — Vibe-code repair scorecard", description: "A security scorecard and repair-quote workflow for AI-built apps"};

export default function RootLayout({children}: Readonly<{children: React.ReactNode}>) {
  return <html lang="en"><body>{children}</body></html>;
}
