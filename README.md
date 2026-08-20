# Lumen

Lumen é uma aplicação web demo, em português brasileiro, para reunir fontes de informação e conversar com uma IA fundamentada nesses materiais. A versão atual é navegável sem serviços externos pagos e usa dados demonstrativos realistas para validar UX, arquitetura visual e fluxos essenciais.

## Como executar

```bash
python app.py
```

Acesse `http://localhost:5000`.

## Variáveis de ambiente

- `SESSION_SECRET`: segredo de sessão do Flask. Em desenvolvimento há fallback local; em produção defina um valor seguro.

## O que está implementado

- Painel autenticado simulado com workspaces recentes, favoritos, modelos de uso e continuação de atividade.
- Onboarding curto para nomear workspace, importar fonte e iniciar pergunta.
- Workspace em três áreas no desktop e layout adaptável no celular.
- Biblioteca de fontes com upload/ingestão demo, status assíncronos, filtros, metadados e inclusão/exclusão da conversa.
- Chat com geração simulada, cancelamento, regeneração, cópia, salvar como nota, controles de resposta e modo “Somente minhas fontes”.
- Citações clicáveis com painel de evidência e contexto.
- Notas com editor Markdown, documentos pré-formatados e exportação Markdown/TXT via fallback no navegador.
- Central de ferramentas inteligentes: resumo, comparação, mapa de conceitos, linha do tempo, quiz, cartões, lacunas, contradições, briefing e tarefas.
- Busca global por workspaces, fontes, conversas e notas.
- Histórico de atividades, compartilhamento simulado e configurações de perfil, IA, privacidade e workspace.
- Modo claro/escuro com persistência e preferência do sistema.

## Integrações reais e mocks

- Backend real: Flask serve a SPA, healthcheck e endpoints de validação de fonte e resposta IA.
- Mock/demo: dados de workspaces, fontes, citações, respostas, notas, ferramentas, quiz e processamento assíncrono são simulados no frontend.
- Preparado para evolução: as chamadas de IA e ingestão ficam separadas em endpoints `/api/ai/respond` e `/api/sources/validate`, evitando expor chaves no frontend.

## Limitações conhecidas

- Não há autenticação real, banco de dados, armazenamento persistente, OCR, extração de PDF ou embeddings nesta versão.
- DOCX/PDF export estão representados por uma abstração/fallback; Markdown baixa diretamente.
- O streaming de IA é simulado por estado de carregamento e resposta atrasada.

## Próximos passos recomendados

1. Conectar autenticação e persistência de dados.
2. Implementar pipeline de ingestão com extração de texto, chunking, embeddings e armazenamento vetorial.
3. Substituir respostas mockadas por backend de IA com streaming SSE/WebSocket.
4. Implementar permissões reais de compartilhamento e colaboração.
5. Adicionar testes end-to-end para fluxos críticos.
