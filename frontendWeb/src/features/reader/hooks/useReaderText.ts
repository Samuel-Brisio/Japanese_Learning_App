import { useQuery } from "@tanstack/react-query";
import { getReaderTextById } from "../api/reader-api";

export function useReaderText(userId: string, textId: string) {
    return useQuery({
        queryKey: ["reader", "texts", textId, userId],
        queryFn: () => getReaderTextById(userId, textId),
        enabled: Boolean(userId) && Boolean(textId),
    });
}