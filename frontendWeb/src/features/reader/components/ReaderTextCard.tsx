import type { ReaderTextCatalogItem } from "../types/reader-text-catalog";
import { Link } from "react-router";
import "./ReaderTextCard.css";

interface ReaderTextCardProps {
  text: ReaderTextCatalogItem;
}

export function ReaderTextCard({ text }: ReaderTextCardProps) {
  return (
    <Link to={`/texts/${text.id}`} className="reader-text-card">
      <h3>{text.title}</h3>
      {text.difficultyLevel && <p>Difficulty: {text.difficultyLevel}</p>}
      {text.description && <p>Description: {text.description}</p>}
    </Link>
  );
}