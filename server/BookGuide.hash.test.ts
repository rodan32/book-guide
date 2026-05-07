// @vitest-environment jsdom

import { cleanup, render, screen, waitFor } from "@testing-library/react";
import { createElement } from "react";
import { afterEach, describe, expect, it, vi } from "vitest";
import BookGuide from "../client/src/pages/BookGuide";

const mockBook = {
  id: "crime-and-punishment",
  slug: "crime-and-punishment",
  title: "Crime and Punishment",
  authorId: "fyodor-dostoevsky",
  authorName: "Fyodor Dostoevsky",
  year: 1866,
  era: "Russian realism",
  deck: "A study of crime, conscience, and spiritual reckoning.",
  summary: "A former student commits murder and is forced toward confession and renewal.",
  themes: ["crime", "conscience", "redemption"],
  characters: [
    {
      id: "raskolnikov",
      name: "Rodion Romanovich Raskolnikov",
      role: "Protagonist",
      description: "An impoverished former student whose theory of exceptional people leads him to murder.",
      traits: ["proud", "isolated"],
    },
  ],
  places: [
    {
      id: "haymarket",
      name: "Haymarket Square",
      description: "A crowded Petersburg district central to the novel's social pressure.",
      significance: "It brings Raskolnikov into contact with rumor, chance, and confession.",
    },
  ],
  plotPoints: [
    {
      id: "murder",
      label: "Part I",
      title: "Theory approaches deed",
      summary: "Raskolnikov tests his idea through the murder of Alyona Ivanovna and Lizaveta.",
      anchors: ["Raskolnikov", "Alyona Ivanovna"],
    },
  ],
  relationships: [
    {
      id: "raskolnikov-sonya",
      sourceId: "raskolnikov",
      targetId: "sonya",
      sourceLabel: "Raskolnikov",
      targetLabel: "Sonya",
      relation: "confessor and moral witness",
      explanation: "Sonya becomes the spiritual witness who urges confession.",
    },
  ],
};

vi.mock("@/lib/trpc", () => ({
  trpc: {
    literature: {
      books: {
        useQuery: () => ({ data: [mockBook], isLoading: false, error: null }),
      },
      book: {
        useQuery: () => ({ data: mockBook, isLoading: false, error: null }),
      },
    },
  },
}));

afterEach(() => {
  cleanup();
  window.history.replaceState(null, "", "/");
});

describe("BookGuide hash tab behavior", () => {
  it("initializes the active tab from window.location.hash", () => {
    window.history.replaceState(null, "", "/books/crime-and-punishment#places");

    render(createElement(BookGuide, { slug: "crime-and-punishment" }));

    expect(screen.getByRole("tab", { name: "Places" }).getAttribute("aria-selected")).toBe("true");
    expect(screen.getByRole("tabpanel", { name: "Places" })).toBeTruthy();
  });

  it("responds to hashchange events for category hashes", async () => {
    window.history.replaceState(null, "", "/books/crime-and-punishment#characters");

    render(createElement(BookGuide, { slug: "crime-and-punishment" }));
    expect(screen.getByRole("tab", { name: "Characters" }).getAttribute("aria-selected")).toBe("true");

    window.history.replaceState(null, "", "/books/crime-and-punishment#relationships");
    window.dispatchEvent(new HashChangeEvent("hashchange"));

    await waitFor(() => {
      expect(screen.getByRole("tab", { name: "Relationships" }).getAttribute("aria-selected")).toBe("true");
    });
  });
});
