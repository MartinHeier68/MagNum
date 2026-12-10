totr = RIGHT('0' || (LENGTH(STRIP(CHAR(TOTALROWS))) - 1), 2) ||
       '#' ||
       SUBSTR(STRIP(CHAR(TOTALROWS)), 1, 1)
