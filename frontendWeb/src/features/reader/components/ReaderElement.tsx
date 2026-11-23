import type { ReaderWordElement, ReaderTextElement } from "../types/reader-text-element";
import type { FuriganaMode } from "../types/furigana-mode";
import {ReaderWord} from "./ReaderWord";

interface ReaderElementProps {
  element: ReaderTextElement;
  furiganaMode: FuriganaMode;
  onSelectWord: (word: ReaderWordElement) => void;
}

export function ReaderElement({ element, furiganaMode, onSelectWord }: ReaderElementProps) {
  if (element.type === "word") {
    return (
      <ReaderWord word={element} furiganaMode={furiganaMode} onSelectWord={onSelectWord} />
    );
  }

  return <span>{element.content}</span>;
}