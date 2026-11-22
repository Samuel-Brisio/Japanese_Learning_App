import { Link, useParams } from "react-router";
import { useReaderText } from "../hooks/useReaderText";
import { ReaderSentence } from "../components/ReaderSentence";
import { useState } from "react";
import type { FuriganaMode } from "../types/furigana-mode";
import type { ReaderTextElement } from "../types/reader-text-element";

interface ReaderWordProps {
  word: ReaderTextElement;
  furiganaMode: FuriganaMode;
  onSelectWord: (word: ReaderTextElement) => void;
}

export function ReaderTextPage() {
  const { textId } = useParams<{ textId: string }>();
  const [furiganaMode, setFuriganaMode] = useState<FuriganaMode>("SHOW");


  // Temporary until authentication is implemented.
  const userId = "fb37613b-82e0-4b79-87a5-eae7ec577b5e";

  const { data, isPending, isError, error } = useReaderText(
    userId,
    textId ?? "",
  );

  // TODO 1: Handle a missing textId.
  if (!textId) {
    return <div>Text ID is missing.</div>;
  }

  // TODO 2: Handle loading.
  if (isPending) {
    return <div>Loading...</div>;
  }

  // TODO 3: Handle errors.
  if (isError) {
    return (
      <div>
        <p>Error occurred while fetching the text</p>
        <p>{error.message}</p>
      </div>
    );
  }

  return (
    <div>
      {/* Display a link back to the catalog. */}
      <div>
        <Link to="/texts">Back to Catalog</Link>
      </div>

      {/* Display the text title. */}
      <h1>{data.text.title.content}</h1>

      {/* Display the furigana toggle button. */}
      <button onClick={() => setFuriganaMode(furiganaMode === "SHOW" ? "HIDE" : "SHOW")}>
        {furiganaMode === "SHOW" ? "Hide Furigana" : "Show Furigana"}
      </button>

      {/* Render all sentences. */}
      {data.text.sentences.map((sentence, index) => (
        <ReaderSentence key={index} sentence={sentence} furiganaMode={furiganaMode} />
      ))} 
    </div>
  )
}