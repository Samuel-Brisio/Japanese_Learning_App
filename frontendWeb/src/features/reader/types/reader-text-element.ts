export interface ReaderWordElement {
  type: "word";
  content: string;
  reading?: string;
  wordId?: string;
  canonicalWordId?: string;
  lemma?: string;
}

export interface ReaderNonWordElement {
  type: "particle" | "punctuation" | "whitespace" | "other";
  content: string;
}

export type ReaderTextElement =
  | ReaderWordElement
  | ReaderNonWordElement;