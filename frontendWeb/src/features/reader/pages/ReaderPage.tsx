import { Link, useParams } from "react-router-dom";

export function ReadTextPage() {
  const { textId } = useParams<{ textId: string }>();

  return (
    <main>
      <Link to="/texts">← Back to text library</Link>

      <h1>Reading Text</h1>
      <p>Text ID: {textId}</p>
    </main>
  );
}