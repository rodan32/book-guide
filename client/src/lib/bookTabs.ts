export type BookTab = "characters" | "places" | "plot" | "relationships";

export const bookTabs: BookTab[] = ["characters", "places", "plot", "relationships"];

export function getBookTabFromHash(rawHash: string | undefined | null): BookTab {
  const hash = (rawHash ?? "").replace("#", "");
  return bookTabs.includes(hash as BookTab) ? (hash as BookTab) : "characters";
}
