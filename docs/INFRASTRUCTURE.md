# INVENTÁRIO DE INFRAESTRUTURA E SUSTENTAÇÃO (IES CORE)

**Projeto:** [Nome do Projeto]  
**Responsável:** Especialidade `infrastructure`  

---

## 1. Ambientes Operacionais
| Ambiente | Provedor / Plataforma | URL / Endpoint | Finalidade |
| :--- | :--- | :--- | :--- |
| **Local** | Node.js / Vite | `http://localhost:4321` | Desenvolvimento e testes rápidos |
| **Homologação** | Cloudflare Pages / Vercel Preview | `https://staging.[dominio].com` | Validação de Portão 1 e 2 |
| **Produção** | Cloudflare Pages / Vercel / VPS | `https://[dominio].com` | Tráfego final dos usuários |

## 2. Rede, DNS e Certificados
- **Registrador de Domínio:** [Ex.: Registro.br / Cloudflare Registrar]
- **DNS Primário:** [Ex.: Cloudflare DNS gerido com proxy ativado]
- **SSL / TLS:** [Ex.: Certificado Universal Cloudflare com TLS 1.3 obrigatório e HSTS ativo]

## 3. Persistência e Armazenamento
- **Banco de Dados:** [Tecnologia, provedor, tamanho provisionado]
- **Armazenamento de Assets:** [Bucket S3 compatível / Cloudflare R2 / Local estático]

## 4. Política de Backup e Recuperação de Desastres (DRP)
- **Frequência de Backup:** Diária / Semanal / Pré-deploy
- **Destino do Armazenamento:** Armazenamento externo redundante geograficamente
- **Procedimento Auditado de Restauração:**
  1. Identificar o snapshot íntegro mais recente.
  2. Provisionar instância temporária de validação.
  3. Executar script de restauração e verificar contagem de registros.
  4. Redirecionar ponteiros de conexão após confirmação de integridade.

> **AVISO DE SEGURANÇA:** Nunca documente senhas, chaves de API ou strings de conexão com credenciais neste arquivo.
