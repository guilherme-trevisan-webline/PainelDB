USE {DB};

INSERT INTO permissoesgrupos (
    pergrugruposidfk,
    pergrumodulosidfk,
    pergrutipopermissao
)
VALUES (
    (SELECT gruid
     FROM grupos
     WHERE grunome = 'WEBLINE SISTEMAS'),
    (SELECT modid
     FROM modulos
     WHERE modpagina = '{tipoimportacao}'),
    0
);

INSERT INTO permissoesgrupos (
    pergrugruposidfk,
    pergrumodulosidfk,
    pergrutipopermissao
)
VALUES (
    (SELECT gruid
     FROM grupos
     WHERE grunome = 'WEBLINE SISTEMAS'),
    (SELECT modid
     FROM modulos
     WHERE modpagina = '{tipoimportacao}'),
    1
);

INSERT INTO permissoesgrupos (
    pergrugruposidfk,
    pergrumodulosidfk,
    pergrutipopermissao
)
VALUES (
    (SELECT gruid
     FROM grupos
     WHERE grunome = 'WEBLINE SISTEMAS'),
    (SELECT modid
     FROM modulos
     WHERE modpagina = '{tipoimportacao}'),
    2
);

INSERT INTO permissoesgrupos (
    pergrugruposidfk,
    pergrumodulosidfk,
    pergrutipopermissao
)
VALUES (
    (SELECT gruid
     FROM grupos
     WHERE grunome = 'WEBLINE SISTEMAS'),
    (SELECT modid
     FROM modulos
     WHERE modpagina = '{tipoimportacao}'),
    3
);