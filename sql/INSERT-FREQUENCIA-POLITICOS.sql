
USE {DB};

TRUNCATE TABLE frequenciassessoes;

SET @limite = (
    SELECT GREATEST(COUNT(*) - 2, 0)
    FROM gestoespoliticos gp
    LEFT JOIN gestoes ge
        ON ge.gesid = gp.gespolgestoesidfk
    WHERE CURRENT_TIMESTAMP BETWEEN ge.gesdatainicial AND ge.gesdatafinal
);

SET @sql = CONCAT(
    'INSERT INTO frequenciassessoes (
        fresespoliticoidfk,
        fresesdatahora,
        fresessessaoidfk,
        fresespresenca,
        fresituacoesfrequenciasidfk
    )
    SELECT
        gp.gespolpoliticosidfk,
        CURRENT_TIMESTAMP,
        IFNULL(
            (
                SELECT sesid
                FROM sessoes
                WHERE sesstatus LIKE ''%Andamento%''
                LIMIT 1
            ),
            (
                SELECT sesid
                FROM sessoes
                ORDER BY sesid DESC
                LIMIT 1
            )
        ),
        1,
        1
    FROM gestoespoliticos gp
    LEFT JOIN politicos po
        ON po.polid = gp.gespolpoliticosidfk
    LEFT JOIN gestoes ge
        ON ge.gesid = gp.gespolgestoesidfk
    WHERE CURRENT_TIMESTAMP BETWEEN ge.gesdatainicial AND ge.gesdatafinal
    LIMIT ',
    @limite
);

PREPARE stmt FROM @sql;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;