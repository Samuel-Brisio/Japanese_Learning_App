import type { ReaderWordElement, ReaderTextElement } from "../types/reader-text-element";
import type { FuriganaMode } from "../types/furigana-mode";

import "./ReaderWord.css";

interface ReaderWordProps {
  word: ReaderWordElement;
  furiganaMode: FuriganaMode;
  onSelectWord: (word: ReaderWordElement) => void;
}

export function ReaderWord ({ word, furiganaMode, onSelectWord }: ReaderWordProps) {
  
  const containsKanji = /\p{Script=Han}/u.test(word.content);  
  if (word.reading && furiganaMode === "SHOW" && containsKanji)
    return (
    <button className="reader-word" onClick={() => onSelectWord(word)}>
      <ruby>
          {word.content}
          <rt>{word.reading}</rt>
      </ruby>
    </button>
  )
  return <button className="reader-word" onClick={() => onSelectWord(word)}>{word.content}</button>;
}