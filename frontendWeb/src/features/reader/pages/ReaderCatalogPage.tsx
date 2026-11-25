import { ReaderTextCard } from "../components/ReaderTextCard";
import { useReaderTexts } from "../hooks/useReaderTexts";
import { Link } from "react-router";

import "./ReaderCatalogPage.css";

export function ReaderCatalogPage() {
  let userId = "fb37613b-82e0-4b79-87a5-eae7ec577b5e";
  const { data, isPending, isError, error } = useReaderTexts(userId);
  if (isPending) {
    return <div>Loading...</div>;
  }
  if (isError) {
    return (
      <div>
      <p>Error occurred while fetching reader texts</p>
      <p>{error.message}</p>
      </div>
    )
        
  }
  
  if (data.texts.length === 0) {
      return <div>No texts available.</div>;
  }

  return (
    <div className="reader-catalog-page">
      <h1 className="catalog-title">Reading Catalog</h1>
      <p className="catalog-description">Explore texts in Japanese and practice your reading.</p>
      <div className="reader-texts-display">
        {data.texts.map((text) => (
          <ReaderTextCard key={text.id} text={text} />
        ))}
      </div>
    </div>
  );
}