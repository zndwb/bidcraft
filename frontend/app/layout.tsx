import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "BidCraft Sprint 1 Demo",
  description: "BidCraft AI Sprint 1 frontend demo"
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="zh-CN">
      <body>{children}</body>
    </html>
  );
}
