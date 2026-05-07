import React from "react";
import LiteraryLayout from "@/components/LiteraryLayout";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent } from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { getBookTabFromHash, bookTabs, type BookTab } from "@/lib/bookTabs";
import { trpc } from "@/lib/trpc";
import { ArrowRight, BookMarked, GitBranch, MapPin, UsersRound } from "lucide-react";
import { useEffect, useState } from "react";
import { Link } from "wouter";

function getHashTab(): BookTab {
  if (typeof window === "undefined") return "characters";
  return getBookTabFromHash(window.location.hash);
}

export default function BookGuide({ slug }: { slug: string }) {
  const { data: book, isLoading, error } = trpc.literature.book.useQuery({ slug });
  const [activeTab, setActiveTab] = useState<BookTab>(() => getHashTab());

  useEffect(() => {
    const syncFromHash = () => setActiveTab(getHashTab());
    syncFromHash();
    window.addEventListener("hashchange", syncFromHash);
    return () => window.removeEventListener("hashchange", syncFromHash);
  }, [slug]);

  function handleTabChange(value: string) {
    const next = getBookTabFromHash(value);
    setActiveTab(next);
    if (typeof window !== "undefined") {
      window.history.replaceState(null, "", `${window.location.pathname}${window.location.search}#${next}`);
    }
  }

  if (isLoading) {
    return (
      <LiteraryLayout>
        <main className="container py-16">
          <Skeleton className="h-24 max-w-4xl rounded-3xl bg-white/60" />
          <Skeleton className="mt-8 h-96 rounded-[2rem] bg-white/60" />
        </main>
      </LiteraryLayout>
    );
  }

  if (error || !book) {
    return (
      <LiteraryLayout>
        <main className="container py-24">
          <p className="overline mb-4">Missing volume</p>
          <h1 className="section-heading">This book is not in the atlas yet.</h1>
          <Link href="/" className="mt-8 inline-flex text-xl underline">Return to the shelf</Link>
        </main>
      </LiteraryLayout>
    );
  }

  return (
    <LiteraryLayout>
      <main>
        <section className="container grid gap-10 py-14 lg:grid-cols-[0.88fr_1.12fr] lg:py-20">
          <aside className="border-r-0 border-[var(--line)] lg:border-r lg:pr-10">
            <p className="overline mb-8">{book.authorName} · {book.publication}</p>
            <h1 className="font-display text-[clamp(4rem,11vw,10rem)] font-black uppercase leading-[0.82] tracking-[-0.08em]">{book.title}</h1>
          </aside>
          <div className="flex flex-col justify-end gap-8">
            <p className="font-serif text-3xl leading-snug text-[var(--ink)]">{book.editorialDeck}</p>
            <p className="text-xl leading-9 text-[var(--muted)]">{book.overview}</p>
            <dl className="grid gap-4 border-y border-[var(--line)] py-6 md:grid-cols-3">
              <Meta label="Original title" value={book.originalTitle} />
              <Meta label="Setting" value={book.setting} />
              <Meta label="Structure" value={book.structureNote} />
            </dl>
            <div className="flex flex-wrap gap-2">
              {book.themes.map((theme) => <Badge key={theme} className="rounded-full bg-[var(--ink)] px-4 py-2 text-base text-[var(--paper)]">{theme}</Badge>)}
            </div>
          </div>
        </section>

        <section className="border-t border-[var(--line)] bg-[var(--paper-strong)] py-12">
          <div className="container">
            <Tabs value={activeTab} onValueChange={handleTabChange} className="w-full">
              <TabsList className="grid h-auto w-full grid-cols-2 gap-2 rounded-full border border-[var(--line)] bg-white/55 p-2 lg:grid-cols-4">
                <TabsTrigger value="characters" className="rounded-full py-3 text-lg">Characters</TabsTrigger>
                <TabsTrigger value="places" className="rounded-full py-3 text-lg">Places</TabsTrigger>
                <TabsTrigger value="plot" className="rounded-full py-3 text-lg">Plot Points</TabsTrigger>
                <TabsTrigger value="relationships" className="rounded-full py-3 text-lg">Relationships</TabsTrigger>
              </TabsList>

              <TabsContent id="characters" value="characters" className="mt-10 scroll-mt-36">
                <GuideHeader icon={<UsersRound />} label="Character guide" title="Major figures and moral positions" />
                <div className="mt-8 grid gap-5 md:grid-cols-2">
                  {book.characters.map((character) => (
                    <Card key={character.id} className="guide-card">
                      <CardContent className="p-7">
                        <p className="overline mb-3">{character.role}</p>
                        <h3 className="font-display text-4xl font-black tracking-[-0.04em]">{character.name}</h3>
                        <p className="mt-4 text-xl leading-8 text-[var(--muted)]">{character.description}</p>
                        <div className="mt-5 flex flex-wrap gap-2">
                          {character.traits.map((trait) => <Badge key={trait} variant="outline" className="rounded-full border-[var(--line)] px-3 py-1 text-sm">{trait}</Badge>)}
                        </div>
                      </CardContent>
                    </Card>
                  ))}
                </div>
              </TabsContent>

              <TabsContent id="places" value="places" className="mt-10 scroll-mt-36">
                <GuideHeader icon={<MapPin />} label="Places guide" title="Locations as narrative pressure" />
                <div className="mt-8 grid gap-5 lg:grid-cols-3">
                  {book.places.map((place) => (
                    <Card key={place.id} className="guide-card">
                      <CardContent className="p-7">
                        <h3 className="font-display text-4xl font-black tracking-[-0.04em]">{place.name}</h3>
                        <p className="mt-4 text-xl leading-8 text-[var(--muted)]">{place.description}</p>
                        <p className="mt-5 border-t border-[var(--line)] pt-5 text-lg leading-7"><strong>Significance:</strong> {place.significance}</p>
                      </CardContent>
                    </Card>
                  ))}
                </div>
              </TabsContent>

              <TabsContent id="plot" value="plot" className="mt-10 scroll-mt-36">
                <GuideHeader icon={<BookMarked />} label="Plot points guide" title="A section-by-section reading path" />
                <div className="mt-8 space-y-5">
                  {book.plotPoints.map((point) => (
                    <Card key={point.id} className="guide-card overflow-hidden">
                      <CardContent className="grid gap-6 p-0 lg:grid-cols-[220px_1fr]">
                        <div className="border-b border-[var(--line)] bg-white/60 p-7 lg:border-b-0 lg:border-r">
                          <p className="overline">{point.label}</p>
                          <h3 className="mt-4 font-display text-4xl font-black tracking-[-0.04em]">{point.title}</h3>
                        </div>
                        <div className="p-7">
                          <p className="text-xl leading-9 text-[var(--muted)]">{point.summary}</p>
                          <div className="mt-5 flex flex-wrap gap-2">
                            {point.anchors.slice(0, 5).map((anchor) => <Badge key={anchor} variant="outline" className="rounded-full border-[var(--line)] px-3 py-1 text-sm">{anchor}</Badge>)}
                          </div>
                        </div>
                      </CardContent>
                    </Card>
                  ))}
                </div>
              </TabsContent>

              <TabsContent id="relationships" value="relationships" className="mt-10 scroll-mt-36">
                <GuideHeader icon={<GitBranch />} label="Relationship index" title="Structured graph of characters, places, and plot" />
                <div className="mt-8 grid gap-6 lg:grid-cols-[0.8fr_1.2fr]">
                  <div className="relationship-map" aria-label="Visual relationship graph">
                    {book.relationships.map((relationship, index) => (
                      <div key={relationship.id} className="relationship-node" style={{ marginLeft: `${(index % 3) * 1.4}rem` }}>
                        <span>{relationship.sourceLabel}</span>
                        <ArrowRight className="h-5 w-5" aria-hidden="true" />
                        <span>{relationship.targetLabel}</span>
                      </div>
                    ))}
                  </div>
                  <div className="overflow-hidden rounded-[2rem] border border-[var(--line)] bg-white/65">
                    <Table>
                      <TableHeader>
                        <TableRow>
                          <TableHead className="text-base">Source</TableHead>
                          <TableHead className="text-base">Relation</TableHead>
                          <TableHead className="text-base">Target</TableHead>
                          <TableHead className="text-base">Explanation</TableHead>
                        </TableRow>
                      </TableHeader>
                      <TableBody>
                        {book.relationships.map((relationship) => (
                          <TableRow key={relationship.id}>
                            <TableCell className="text-lg font-semibold">{relationship.sourceLabel}</TableCell>
                            <TableCell className="text-lg italic">{relationship.relation}</TableCell>
                            <TableCell className="text-lg font-semibold">{relationship.targetLabel}</TableCell>
                            <TableCell className="text-lg leading-7 text-[var(--muted)]">{relationship.explanation}</TableCell>
                          </TableRow>
                        ))}
                      </TableBody>
                    </Table>
                  </div>
                </div>
              </TabsContent>
            </Tabs>
          </div>
        </section>
      </main>
    </LiteraryLayout>
  );
}

function Meta({ label, value }: { label: string; value: string }) {
  return (
    <div>
      <dt className="overline mb-2">{label}</dt>
      <dd className="text-lg leading-7 text-[var(--muted)]">{value}</dd>
    </div>
  );
}

function GuideHeader({ icon, label, title }: { icon: React.ReactNode; label: string; title: string }) {
  return (
    <div className="flex flex-col gap-4 md:flex-row md:items-end md:justify-between">
      <div>
        <p className="overline mb-3 inline-flex items-center gap-2 [&_svg]:h-5 [&_svg]:w-5">{icon}{label}</p>
        <h2 className="section-heading">{title}</h2>
      </div>
    </div>
  );
}
