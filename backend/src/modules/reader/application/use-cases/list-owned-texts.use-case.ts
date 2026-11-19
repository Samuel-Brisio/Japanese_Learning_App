import { Inject, Injectable } from '@nestjs/common';
import { TEXT_REPOSITORY } from '../../domain/ports/text.repository.js';
import type { TextRepository } from '../../domain/ports/text.repository.js';
import { TextSummaryDto } from '../dtos/text-summary.dto.js';
import { textSummaryMapper } from '../mappers/text-summary.mapper.js';

@Injectable()
export class ListOwnedTextsUseCase {
  constructor(
    @Inject(TEXT_REPOSITORY)
    private readonly textRepository: TextRepository,
  ) {}

  async execute(ownerId: string): Promise<{ texts: TextSummaryDto[] }> {
    const texts = await this.textRepository.findOwned(ownerId);
    const catalogItems = texts.map((text) => textSummaryMapper(text));
    return {
      texts: catalogItems,
    };
  }
}
