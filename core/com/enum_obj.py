class ParamsType:
    STRING = "Str"
    INT = 'Int'
    FLOAT = 'Float'
    BOOL = 'Bool'


ParamsTypeMap = {
    int: ParamsType.INT,
    float: ParamsType.FLOAT,
    str: ParamsType.STRING,
    bool: ParamsType.BOOL
}
