import oracledb

from config import (
    DB_USER,
    DB_PASSWORD,
    DB_HOST,
    DB_PORT,
    DB_SERVICE,
    ORACLE_CLIENT_PATH
)


# Initialize Oracle Client
oracledb.init_oracle_client(
    lib_dir=ORACLE_CLIENT_PATH
)


def get_connection():

    connection = oracledb.connect(
        user=DB_USER,
        password=DB_PASSWORD,
        dsn=f"{DB_HOST}:{DB_PORT}/{DB_SERVICE}"
    )

    return connection