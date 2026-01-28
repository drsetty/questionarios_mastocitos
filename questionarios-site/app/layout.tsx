import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Questionários de Ativação de Mastócitos",
  description: "Questionários para avaliação de ativação de mastócitos e síndrome de liberação de mediadores",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="pt-BR">
      <body className="antialiased">{children}</body>
    </html>
  );
}
