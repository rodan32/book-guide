import LiteraryLayout from "@/components/LiteraryLayout";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";
import { trpc } from "@/lib/trpc";
import { ArrowRight, Database, GitBranch, LibraryBig, Search } from "lucide-react";
import { Link } from "wouter";

export default function Home() {
  const { data: books = [], isLoading } = trpc.literature.books.useQuery();
  const { data: library } = trpc.literature.library.useQuery();

  return (
    <LiteraryLayout>
      <main>
        <section className="container grid min-h-[78vh] gap-10 py-14 lg:grid-cols-[1.15fr_0.85fr] lg:items-end lg:py-24">
          <div className="max-w-5xl">
            <p className="overline mb-8">Dostoevsky launch edition · reusable author-scoped framework</p>
            <h1 className="font-display text-[clamp(4.8rem,15vw,15.5rem)] font-black uppercase leading-[0.78] tracking-[-0.09em] text-[var(--ink)]">
              Read the<br />Novel's<br />Hidden Map
            </h1>
            <div className="mt-10 grid gap-6 border-t border-[var(--line)] pt-8 md:grid-cols-[1fr_1.2fr]">
              <p className="font-serif text-3xl leading-snug text-[var(--ink)]">
                A bright, large-type guide to characters, places, plot movements, and relationships in major fiction.
              </p>
              <p className="text-xl leading-9 text-[var(--muted)]">
                Begin with three Dostoevsky novels, then extend the same hierarchy to Cormac McCarthy, Gene Wolfe, and other authors without changing the structure. The top navigation stays book-title-first; the data remains author → books → content underneath.
              </p>
            </div>
            <div className="mt-10 flex flex-wrap gap-4">
              {books[0] && (
                <Button asChild size="lg" className="rounded-full bg-[var(--ink)] px-8 py-7 text-lg text-[var(--paper)] hover:bg-[var(--accent)]">
                  <Link href={`/books/${books[0].slug}`}>Start with {books[0].title}<ArrowRight className="ml-2 h-5 w-5" /></Link>
                </Button>
              )}
              <Button asChild variant="outline" size="lg" className="rounded-full border-[var(--ink)] bg-transparent px-8 py-7 text-lg">
                <Link href="/search"><Search className="mr-2 h-5 w-5" />Search the atlas</Link>
              </Button>
            </div>
          </div>

          <aside className="editorial-panel lg:mb-10">
            <p className="overline">Framework</p>
            <div className="mt-8 space-y-8">
              <div>
                <p className="stat-number">3</p>
                <p className="text-xl text-[var(--muted)]">launch novels with linked guides</p>
              </div>
              <div className="grid grid-cols-2 gap-4 border-y border-[var(--line)] py-6">
                <MiniMetric icon={<LibraryBig />} label="Book-first browsing" />
                <MiniMetric icon={<Database />} label="Modular data layer" />
                <MiniMetric icon={<GitBranch />} label="Relationship index" />
                <MiniMetric icon={<Search />} label="Full-text search" />
              </div>
              <div>
                <p className="overline mb-3">Future expansion targets</p>
                <div className="flex flex-wrap gap-2">
                  {library?.futureExpansionTargets.map((target) => (
                    <Badge key={target} variant="outline" className="rounded-full border-[var(--line)] px-4 py-2 text-base text-[var(--muted)]">{target}</Badge>
                  ))}
                </div>
              </div>
            </div>
          </aside>
        </section>

        <section className="border-y border-[var(--line)] bg-[var(--paper-strong)] py-16">
          <div className="container">
            <div className="flex flex-col justify-between gap-6 md:flex-row md:items-end">
              <div>
                <p className="overline mb-3">Book title primary navigation</p>
                <h2 className="section-heading">The Dostoevsky shelf</h2>
              </div>
              <p className="max-w-2xl text-xl leading-8 text-[var(--muted)]">
                Each card exposes the same pluggable schema: characters, places, plot points, and relationship records. New authors add books to the shelf without reshaping the interface.
              </p>
            </div>

            <div className="mt-10 grid gap-6 lg:grid-cols-3">
              {isLoading
                ? [0, 1, 2].map((item) => <Skeleton key={item} className="h-96 rounded-[2rem] bg-white/50" />)
                : books.map((book, index) => (
                    <Link key={book.slug} href={`/books/${book.slug}`} className="book-card group">
                      <CardContent className="flex h-full flex-col p-8">
                        <div className="mb-12 flex items-center justify-between border-b border-[var(--line)] pb-5">
                          <span className="overline">0{index + 1}</span>
                          <span className="overline">{book.authorName}</span>
                        </div>
                        <h3 className="font-display text-5xl font-black leading-none tracking-[-0.05em] text-[var(--ink)]">{book.title}</h3>
                        <p className="mt-6 text-xl leading-8 text-[var(--muted)]">{book.editorialDeck}</p>
                        <div className="mt-auto grid grid-cols-2 gap-3 pt-10 text-base text-[var(--muted)]">
                          <span>{book.counts.characters} characters</span>
                          <span>{book.counts.places} places</span>
                          <span>{book.counts.plotPoints} plot points</span>
                          <span>{book.counts.relationships} relationships</span>
                        </div>
                      </CardContent>
                    </Link>
                  ))}
            </div>
          </div>
        </section>
      </main>
    </LiteraryLayout>
  );
}

function MiniMetric({ icon, label }: { icon: React.ReactNode; label: string }) {
  return (
    <div className="flex items-start gap-3 text-[var(--ink)]">
      <span className="mt-1 [&_svg]:h-5 [&_svg]:w-5">{icon}</span>
      <span className="text-lg leading-7">{label}</span>
    </div>
  );
}
