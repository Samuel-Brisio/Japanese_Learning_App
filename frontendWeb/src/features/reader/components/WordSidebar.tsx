import type  { ReaderWordElement } from "../types/reader-text-element";

interface WordSidebarProps {
  word: ReaderWordElement;
  onClose: () => void;
}

export function WordSidebar( { word, onClose }: WordSidebarProps) {
    console.log("WordSidebar props:", { word, onClose });
    return (
        <div className="word-sidebar">
            <button className="close-button" onClick={onClose}>X</button>
            <section>
                <p>WORD DETAILS</p>
                <h2>{word.content}</h2>
                <p>Reading: {word.reading}</p>
            </section>
            <section>
                <p>MEANING</p>
                <p>eaten</p>
                <p>Verb · Polite past tense</p>
                <div>
                    <p> Dictionary definition</p>
                    <p>{word.lemma} (たべる) - to eat</p>
                </div>
            </section>
            <section>
                <p>EXAMPLES</p>
                <ul>
                    <li>
                        <p>食べましたか？</p>
                        <p>Did you eat?</p>
                    </li>
                </ul>
            </section>
        </div>      
    )
}
