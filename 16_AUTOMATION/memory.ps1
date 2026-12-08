param(
    [Parameter(ValueFromRemainingArguments=$true)]
    [string[]]$ArgsList
)
python "$PSScriptRoot\memory_cli.py" @ArgsList
