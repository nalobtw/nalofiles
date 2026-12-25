column_padding = 2

art = {
  source = "./logos/tux.txt"
}

function fetch()
  return {
    columns = {
      art.out,
      {
        user.name .. "@" .. host.name,
        "------------",
        "os:       " .. "larp os™ | " .. string.lower(os.name),
        "model:    " .. "lenovo thinkpad x1 carbon gen 7",
        "shell:    " .. string.lower(shell.name),
				"uptime:   " .. string.lower(uptime.pretty),
				"memory:   " .. string.format("%.1f/%.1f gb", memory.used_gb, memory.total_gb),
				"disk:     " .. string.format("%.1f/%.1f gb", disk.used_gb, disk.total_gb),
      },
    }
  }
end
