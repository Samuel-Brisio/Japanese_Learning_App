import { Link } from "react-router-dom";

export function TextListPage() {
  return (
    <main>
      <h1>Japanese Text Library</h1>
      <p>Select a text to start reading.</p>

      <ul>
        <li>
          <Link to="/texts/sample-text">日本語の勉強</Link>
        </li>
      </ul>
    </main>
  );
}