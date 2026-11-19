import type { ReaderTextCatalogResponse } from "../types/reader-text-catalog";
import type { ReaderTextResponse } from "../types/reader-text";
import { http } from "../../../lib/http";

export async function getReaderTexts(
  userId: string
): Promise<ReaderTextCatalogResponse> {
    
    const params = new URLSearchParams({userId});
    return http.get<ReaderTextCatalogResponse>(`/reader/texts?${params.toString()}`);

}

export async function getReaderTextById(
    userId: string,
    textId: string,
): Promise<ReaderTextResponse> {
    const params = new URLSearchParams({userId});
    return http.get<ReaderTextResponse>(`/reader/texts/${encodeURIComponent(textId)}?${params.toString()}`);
}