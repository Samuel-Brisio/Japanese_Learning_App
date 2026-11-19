import { TextSummaryDto } from '../dtos/text-summary.dto.js';
import {Text} from '../../domain/models/text.entity.js';

export function textSummaryMapper(text: Text): TextSummaryDto {
  const textSummary: TextSummaryDto = new TextSummaryDto();
  textSummary.id = text.id;
  textSummary.title = text.text.title.content;
  textSummary.description = 'Need to implement description'; // Placeholder for description
  textSummary.difficultyLevel = 'TODO'; // Placeholder for difficulty level
  textSummary.createdAt = text.createdAt;
  
  return textSummary;
}