USE {DB};

DELETE 
FROM permissoesgrupos 
WHERE pergrugruposidfk = (SELECT gruid FROM grupos WHERE grunome = 'WEBLINE SISTEMAS')
AND pergrumodulosidfk = (SELECT modid FROM modulos WHERE modpagina = 'ImportacaoExportacao');

DELETE 
FROM permissoesgrupos 
WHERE pergrugruposidfk = (SELECT gruid FROM grupos WHERE grunome = 'WEBLINE SISTEMAS')
AND pergrumodulosidfk = (SELECT modid FROM modulos WHERE modpagina = 'ImportacaoExportacaoWcm');

DELETE 
FROM permissoesgrupos 
WHERE pergrugruposidfk = (SELECT gruid FROM grupos WHERE grunome = 'WEBLINE SISTEMAS')
AND pergrumodulosidfk = (SELECT modid FROM modulos WHERE modpagina = 'ImportacaoExportacaoWcmNovo');