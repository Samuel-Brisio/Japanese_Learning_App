import type { ReaderTextElement } from "../types/reader-text-element";
import type { FuriganaMode } from "../types/furigana-mode";

import "./ReaderWord.css";


export type ReaderWordElement =
  ReaderTextElement & { type: "word" };

interface ReaderWordProps {
  word: ReaderWordElement;
  furiganaMode: FuriganaMode;
}

export function ReaderWord ({ word, furiganaMode }: ReaderWordProps) {
  
  const containsKanji = /\p{Script=Han}/u.test(word.content);  
  if (word.reading && furiganaMode === "SHOW" && containsKanji)
    return (
    <span className="reader-word">
      <ruby>
          {word.content}
          <rt>{word.reading}</rt>
      </ruby>
    </span>
  )
  return <span className="reader-word">{word.content}</span>;
}