import type { ReaderTextCatalogItem } from "../types/reader-text-catalog";
import { Link } from "react-router";
import "./ReaderTextCard.css";

interface ReaderTextCardProps {
  text: ReaderTextCatalogItem;
}

export function ReaderTextCard({ text }: ReaderTextCardProps) {
  return (
    <Link to={`/texts/${text.id}`} className="reader-text-card">
      <img src={"src/assets/text_card_place_holder.png"} alt={text.title} className="reader-text-card-image" />
      <div className="reader-text-card-content">
        <h3 className="reader-text-card-title">{text.title}</h3>
        {text.difficultyLevel && <p className="reader-text-card-difficulty">Difficulty: {text.difficultyLevel}</p>}
        {text.description && <p className="reader-text-card-description">Description: {text.description}</p>}
      </div>
    </Link>
  );
}