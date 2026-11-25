import "./NavBar.css";

export function NavBar() {
  return (
    <nav className="navbar">
      <ul className="navbar-links">
        <li className="navbar-logo">
          <img src="src/assets/book_icon.png" alt="Logo" className="navbar-logo-img" />
          <a href="/texts">Home</a>
        </li>
        <li>
          <span>日本語 Learning</span>
        </li>
      </ul>
    </nav>
  );
}
        