import React from "react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { trpc } from "@/lib/trpc";
import { BookOpen, Search } from "lucide-react";
import { FormEvent, ReactNode, useState } from "react";
import { Link, useLocation } from "wouter";

type LiteraryLayoutProps = {
  children: ReactNode;
};

export default function LiteraryLayout({ children }: LiteraryLayoutProps) {
  const { data: books = [] } = trpc.literature.books.useQuery();
  const [location, navigate] = useLocation();
  const [query, setQuery] = useState("");

  function submitSearch(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const trimmed = query.trim();
    if (trimmed.length > 0) {
      navigate(`/search?q=${encodeURIComponent(trimmed)}`);
    }
  }

  return (
    <div className="min-h-screen bg-[var(--paper)] text-[var(--ink)]">
      <header className="sticky top-0 z-30 border-b border-[var(--line)] bg-[color-mix(in_srgb,var(--paper)_92%,white)]/95 backdrop-blur">
        <div className="container flex flex-col gap-4 py-4 lg:flex-row lg:items-center lg:justify-between">
          <Link href="/" className="group inline-flex items-center gap-3 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[var(--accent)]">
            <span className="flex h-12 w-12 items-center justify-center rounded-full border border-[var(--ink)] bg-[var(--paper-strong)] text-[var(--ink)]">
              <BookOpen aria-hidden="true" className="h-6 w-6" />
            </span>
            <span className="leading-none">
              <span className="block text-[0.72rem] font-semibold uppercase tracking-[0.34em] text-[var(--muted)]">Great Fiction</span>
              <span className="font-display text-2xl font-black tracking-[-0.04em]">Reference Atlas</span>
            </span>
          </Link>

          <nav aria-label="Book title navigation" className="flex flex-wrap gap-2 lg:justify-center">
            {books.map((book) => {
              const href = `/books/${book.slug}`;
              const active = location === href;
              return (
                <Link
                  key={book.slug}
                  href={href}
                  className={`nav-title-link ${active ? "nav-title-link-active" : ""}`}
                >
                  {book.title}
                </Link>
              );
            })}
          </nav>

          <form onSubmit={submitSearch} className="flex w-full gap-2 lg:max-w-sm" role="search" aria-label="Search all literary content">
            <Input
              value={query}
              onChange={(event) => setQuery(event.target.value)}
              placeholder="Search characters, places, plot..."
              className="h-12 rounded-full border-[var(--line)] bg-white/70 text-lg"
            />
            <Button type="submit" className="h-12 rounded-full bg-[var(--ink)] px-5 text-[var(--paper)] hover:bg-[var(--accent)]">
              <Search className="h-5 w-5" aria-hidden="true" />
              <span className="sr-only">Search</span>
            </Button>
          </form>
        </div>
      </header>
      {children}
    </div>
  );
}
