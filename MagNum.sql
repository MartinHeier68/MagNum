SELECT
    RIGHT(
        '0' CONCAT
        STRIP(
            CHAR(
                LENGTH(STRIP(CHAR(TOTALROWS))) - 1
            )
        ),
        2
    ) CONCAT
    '#' CONCAT
    SUBSTR(STRIP(CHAR(TOTALROWS)), 1, 1) AS TOTR
FROM SYSIBM.SYSTABLESPACESTATS RT;
