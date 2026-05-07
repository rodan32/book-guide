import { describe, expect, it } from "vitest";
import { getBookTabFromHash } from "../client/src/lib/bookTabs";
import { getAllBooks, getBookBySlug, literaryLibrary, searchLibrary } from "../shared/literaryData";
import { appRouter } from "./routers";
import type { TrpcContext } from "./_core/context";

function createPublicContext(): TrpcContext {
  return {
    user: null,
    req: { protocol: "https", headers: {} } as TrpcContext["req"],
    res: { clearCookie: () => undefined } as unknown as TrpcContext["res"],
  };
}

describe("literary data", () => {
  it("keeps an author-scoped data model while exposing three launch books", () => {
    expect(literaryLibrary.authors).toHaveLength(1);
    expect(literaryLibrary.authors[0]?.books).toHaveLength(3);
    expect(getAllBooks().map((book) => book.slug)).toEqual([
      "crime-and-punishment",
      "the-brothers-karamazov",
      "demons",
    ]);
    expect(literaryLibrary.futureExpansionTargets).toContain("Cormac McCarthy");
    expect(literaryLibrary.futureExpansionTargets).toContain("Gene Wolfe");
  });

  it("populates every launch book with guides and relationship records", () => {
    for (const book of getAllBooks()) {
      expect(book.characters.length).toBeGreaterThanOrEqual(10);
      expect(book.places.length).toBeGreaterThanOrEqual(5);
      expect(book.plotPoints.length).toBeGreaterThanOrEqual(7);
      expect(book.relationships.length).toBeGreaterThanOrEqual(6);
    }
  });

  it("searches across characters, places, and plot points", () => {
    expect(searchLibrary("Sonya").some((result) => result.category === "characters")).toBe(true);
    expect(searchLibrary("monastery").some((result) => result.bookSlug === "the-brothers-karamazov")).toBe(true);
    expect(searchLibrary("nihilism").some((result) => result.bookSlug === "demons")).toBe(true);
  });

  it("builds category-specific search links back into book guide tabs", () => {
    const characterResult = searchLibrary("Sonya").find((result) => result.category === "characters");
    const placeResult = searchLibrary("Haymarket").find((result) => result.category === "places");
    const plotResult = searchLibrary("Theory approaches deed").find((result) => result.category === "plotPoints");

    expect(characterResult?.href).toBe("/books/crime-and-punishment#characters");
    expect(placeResult?.href).toBe("/books/crime-and-punishment#places");
    expect(plotResult?.href).toBe("/books/crime-and-punishment#plot");
  });

  it("maps book guide URL hashes to the correct active tab with an accessible fallback", () => {
    expect(getBookTabFromHash("#characters")).toBe("characters");
    expect(getBookTabFromHash("#places")).toBe("places");
    expect(getBookTabFromHash("#plot")).toBe("plot");
    expect(getBookTabFromHash("#relationships")).toBe("relationships");
    expect(getBookTabFromHash("#unknown")).toBe("characters");
    expect(getBookTabFromHash("")).toBe("characters");
  });
});

describe("literature router", () => {
  it("lists, retrieves, and searches literary content", async () => {
    const caller = appRouter.createCaller(createPublicContext());
    const books = await caller.literature.books();
    expect(books).toHaveLength(3);

    const book = await caller.literature.book({ slug: "crime-and-punishment" });
    expect(book.title).toBe("Crime and Punishment");

    const relationships = await caller.literature.relationships({ slug: "demons" });
    expect(relationships.length).toBeGreaterThanOrEqual(6);

    const results = await caller.literature.search({ query: "Raskolnikov" });
    expect(results[0]?.bookSlug).toBe("crime-and-punishment");
  });
});
