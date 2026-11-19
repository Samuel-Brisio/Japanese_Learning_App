import {type ReaderTextElement} from "./reader-text-element";

export interface ReaderTextBlock {
    content: string;
    elements: ReaderTextElement[];
}

export interface ReaderTextContent {
    title: ReaderTextBlock;
    language: "ja";
    sentences: ReaderTextBlock[];
}

export interface ReaderTextResponse {
    id: string;
    text: ReaderTextContent;
}
