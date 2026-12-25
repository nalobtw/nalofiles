require('vis')

-- Global options
vis.events.subscribe(vis.events.INIT, function()
    vis:command('set theme bordeaux')
    vis.options.autoindent = true
    vis.options.shell = '/usr/local/bin/kwsh'
end)

-- Window options
vis.events.subscribe(vis.events.WIN_OPEN, function(win)
    local opt = win.options
        opt.tabwidth = 2
        opt.numbers = true
        opt.expandtab = true
        opt.showspaces = false
        opt.showtabs = false
end)

-- Plugins
require('plugins/vis-modal')
require('plugins/vis-autoclose')
require('plugins/vis-colorizer')
require('plugins/complete-filename')
require('plugins/vis-lspc')

-- Key mappings
vis:map(vis.modes.VISUAL, ' y', '"+y')
vis:map(vis.modes.NORMAL, ' fm', function()
    vis:command('open .')
    vis:feedkeys('<C-w>k')
    vis:command('wq!')
end, '')
