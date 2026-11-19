export interface ReaderTextCatalogItem {
  id: string;
  title: string;
  description?: string;
  difficultyLevel: "N1" | "N2" | "N3" | "N4" | "N5" | "UNKNOWN" | "TODO";
}

export interface ReaderTextCatalogResponse {
  texts: ReaderTextCatalogItem[];
}
