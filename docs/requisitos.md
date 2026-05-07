# Levantamento de Requisitos – Sistema de Rede de Cinemas

## Requisitos Funcionais

| Código | Descrição |
|--------|-----------|
| RF01 | O sistema deve permitir o cadastro de cinemas com nome, cidade, estado, endereço e capacidade máxima de público. |
| RF02 | O sistema deve permitir o cadastro de filmes com título, duração, gênero, diretor e elenco. |
| RF03 | O sistema deve permitir a criação de sessões, associando um filme a um cinema com data e horário definidos. |
| RF04 | O sistema deve permitir o registro diário do público de cada sessão. |
| RF05 | O sistema deve exibir o total de público por sessão. |
| RF06 | O sistema deve exibir o total de público por cinema. |
| RF07 | O sistema deve exibir o total de público por filme. |
| RF08 | O sistema deve listar os filmes em cartaz por cinema. |

## Regras de Negócio

| Código | Descrição |
|--------|-----------|
| RN01 | Um cinema pode exibir vários filmes em sessões diferentes simultaneamente. |
| RN02 | O público registrado em uma sessão não pode exceder a capacidade máxima do cinema. |
| RN03 | Uma sessão deve ter obrigatoriamente um cinema e um filme associados. |
| RN04 | A duração do filme deve ser maior que zero. |
| RN05 | A capacidade do cinema deve ser maior que zero. |
| RN06 | O elenco do filme pode ser informado como lista separada por vírgulas. |

## Atores do Sistema

- **Funcionário/Administrador:** responsável por cadastrar cinemas, filmes, sessões e registrar o público.
- **Espectador:** consulta informações sobre filmes em cartaz e horários de sessões.
