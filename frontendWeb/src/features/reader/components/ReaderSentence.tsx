import type { FuriganaMode } from "../types/furigana-mode";
import type { ReaderTextBlock } from "../types/reader-text";
import type { ReaderWordElement } from "../types/reader-text-element";
import { ReaderElement } from "./ReaderElement";
import "./ReaderSentence.css";

interface ReaderSentenceProps {
  sentence: ReaderTextBlock;
  furiganaMode: FuriganaMode;
  onSelectWord: (word: ReaderWordElement) => void;
}

export function ReaderSentence({ sentence, furiganaMode, onSelectWord }: ReaderSentenceProps) {
  return (
    <p className="reader-sentence">
      {sentence.elements.map((element, index) => (
        <ReaderElement key={index} element={element} furiganaMode={furiganaMode} onSelectWord={onSelectWord} />
      ))}
    </p>
  );
}