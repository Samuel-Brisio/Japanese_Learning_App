import type { ReaderTextElement } from "../types/reader-text-element";
import type { FuriganaMode } from "../types/furigana-mode";
import {ReaderWord} from "./ReaderWord";

interface ReaderElementProps {
  element: ReaderTextElement;
  furiganaMode: FuriganaMode;
}

export function ReaderElement({ element, furiganaMode }: ReaderElementProps) {
  if (element.type === "word") {
    return (
      <ReaderWord word={element} furiganaMode={furiganaMode} />
    );
  }
  return <span>{element.content}</span>;
}