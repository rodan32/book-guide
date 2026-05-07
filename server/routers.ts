import { COOKIE_NAME } from "@shared/const";
import { getAllBooks, getBookBySlug, literaryLibrary, searchLibrary } from "@shared/literaryData";
import { TRPCError } from "@trpc/server";
import { z } from "zod";
import { getSessionCookieOptions } from "./_core/cookies";
import { systemRouter } from "./_core/systemRouter";
import { publicProcedure, router } from "./_core/trpc";

export const appRouter = router({
  system: systemRouter,
  auth: router({
    me: publicProcedure.query(opts => opts.ctx.user),
    logout: publicProcedure.mutation(({ ctx }) => {
      const cookieOptions = getSessionCookieOptions(ctx.req);
      ctx.res.clearCookie(COOKIE_NAME, { ...cookieOptions, maxAge: -1 });
      return {
        success: true,
      } as const;
    }),
  }),
  literature: router({
    library: publicProcedure.query(() => literaryLibrary),
    books: publicProcedure.query(() =>
      getAllBooks().map((book) => ({
        id: book.id,
        slug: book.slug,
        title: book.title,
        shortTitle: book.shortTitle,
        authorId: book.authorId,
        authorName: book.authorName,
        originalTitle: book.originalTitle,
        publication: book.publication,
        setting: book.setting,
        editorialDeck: book.editorialDeck,
        overview: book.overview,
        themes: book.themes,
        counts: {
          characters: book.characters.length,
          places: book.places.length,
          plotPoints: book.plotPoints.length,
          relationships: book.relationships.length,
        },
      }))
    ),
    book: publicProcedure
      .input(z.object({ slug: z.string().min(1) }))
      .query(({ input }) => {
        const book = getBookBySlug(input.slug);
        if (!book) {
          throw new TRPCError({ code: "NOT_FOUND", message: "Book not found" });
        }
        return book;
      }),
    relationships: publicProcedure
      .input(z.object({ slug: z.string().min(1) }))
      .query(({ input }) => {
        const book = getBookBySlug(input.slug);
        if (!book) {
          throw new TRPCError({ code: "NOT_FOUND", message: "Book not found" });
        }
        return book.relationships;
      }),
    search: publicProcedure
      .input(z.object({ query: z.string().max(120).default("") }))
      .query(({ input }) => searchLibrary(input.query)),
  }),
});

export type AppRouter = typeof appRouter;
