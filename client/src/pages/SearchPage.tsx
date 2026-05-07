import LiteraryLayout from "@/components/LiteraryLayout";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { trpc } from "@/lib/trpc";
import { Search } from "lucide-react";
import { FormEvent, useMemo, useState } from "react";
import { Link, useLocation } from "wouter";

function getInitialQuery(location: string) {
  const queryString = location.split("?")[1] ?? "";
  return new URLSearchParams(queryString).get("q") ?? "";
}

export default function SearchPage() {
  const [location, navigate] = useLocation();
  const initial = useMemo(() => getInitialQuery(location), [location]);
  const [query, setQuery] = useState(initial);
  const { data: results = [], isFetching } = trpc.literature.search.useQuery({ query: initial }, { enabled: initial.trim().length >= 2 });

  function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    navigate(`/search?q=${encodeURIComponent(query.trim())}`);
  }

  return (
    <LiteraryLayout>
      <main className="container py-14 lg:py-20">
        <p className="overline mb-6">Full-text search</p>
        <h1 className="font-display text-[clamp(4rem,12vw,12rem)] font-black uppercase leading-[0.8] tracking-[-0.08em]">Find a thread</h1>
        <p className="mt-8 max-w-3xl text-2xl leading-10 text-[var(--muted)]">
          Search across all character descriptions, place notes, and plot summaries. Results link back to their source book and category.
        </p>

        <form onSubmit={submit} className="mt-10 flex max-w-4xl flex-col gap-3 rounded-full border border-[var(--line)] bg-white/70 p-2 md:flex-row" role="search">
          <Input value={query} onChange={(event) => setQuery(event.target.value)} className="h-14 rounded-full border-0 bg-transparent px-6 text-2xl shadow-none focus-visible:ring-0" placeholder="Try Sonya, monastery, nihilism, Siberia..." />
          <Button type="submit" className="h-14 rounded-full bg-[var(--ink)] px-8 text-lg text-[var(--paper)] hover:bg-[var(--accent)]"><Search className="mr-2 h-5 w-5" />Search</Button>
        </form>

        <section className="mt-12">
          <div className="mb-6 flex items-center justify-between border-b border-[var(--line)] pb-4">
            <h2 className="font-display text-4xl font-black tracking-[-0.04em]">{initial ? `Results for “${initial}”` : "Search the atlas"}</h2>
            {initial && <span className="overline">{isFetching ? "Searching" : `${results.length} matches`}</span>}
          </div>

          {initial.trim().length > 0 && initial.trim().length < 2 ? (
            <p className="text-xl text-[var(--muted)]">Use at least two characters to search the literary data.</p>
          ) : results.length === 0 && initial.trim().length >= 2 && !isFetching ? (
            <p className="text-xl text-[var(--muted)]">No matches yet. Try a character name, place, theme, or plot event.</p>
          ) : (
            <div className="grid gap-5">
              {results.map((result) => (
                <Link key={result.id} href={result.href}>
                  <Card className="guide-card transition hover:-translate-y-1 hover:shadow-[0_22px_70px_rgba(45,33,23,0.10)]">
                    <CardContent className="p-7">
                      <div className="mb-4 flex flex-wrap items-center gap-3">
                        <Badge className="rounded-full bg-[var(--ink)] px-3 py-1 text-[var(--paper)]">{result.category}</Badge>
                        <span className="overline">{result.bookTitle} · {result.authorName}</span>
                      </div>
                      <h3 className="font-display text-4xl font-black tracking-[-0.04em]">{result.title}</h3>
                      <p className="mt-3 text-xl leading-8 text-[var(--muted)]">{result.excerpt}</p>
                    </CardContent>
                  </Card>
                </Link>
              ))}
            </div>
          )}
        </section>
      </main>
    </LiteraryLayout>
  );
}
