import type { FuriganaMode } from "../types/furigana-mode";
import type { ReaderTextBlock } from "../types/reader-text";
import { ReaderElement } from "./ReaderElement";
import "./ReaderSentence.css";

interface ReaderSentenceProps {
  sentence: ReaderTextBlock;
  furiganaMode: FuriganaMode;
}

export function ReaderSentence({ sentence, furiganaMode }: ReaderSentenceProps) {
  return (
    <p className="reader-sentence">
      {sentence.elements.map((element, index) => (
        <ReaderElement key={index} element={element} furiganaMode={furiganaMode} />
      ))}
    </p>
  );
}