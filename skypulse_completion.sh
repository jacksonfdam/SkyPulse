_skypulse_completion() {
    local cur prev opts
    COMPREPLY=()
    cur="${COMP_WORDS[COMP_CWORD]}"
    prev="${COMP_WORDS[COMP_CWORD-1]}"
    opts="search alert check codes currency"

    case "${prev}" in
        search|alert)
            # Fetch airport codes from the python script
            local codes=$(python3 core/airports.py)
            COMPREPLY=( $(compgen -W "${codes}" -- ${cur}) )
            return 0
            ;;
        *)
            ;;
    esac

    COMPREPLY=( $(compgen -W "${opts}" -- ${cur}) )
    return 0
}

complete -F _skypulse_completion ./skypulse.sh
