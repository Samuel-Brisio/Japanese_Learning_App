export type ReaderTextElementType =
  | "word"
  | "particle"
  | "punctuation"
  | "whitespace"
  | "other";

export interface ReaderTextElement {
  type: ReaderTextElementType;
  content: string;
  reading?: string;
  wordId?: string;
  canonicalWordId?: string;
}
