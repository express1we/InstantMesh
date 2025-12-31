module.exports = (info) => {
  let menu = []

  menu.push({
    text: "Install",
    href: "install.js",
    icon: "install"
  })

  menu.push({
    text: "Start",
    href: "start.js",
    icon: "play",
    when: "{{!running('start.js')}}"
  })

  menu.push({
    text: "Stop",
    href: "start.js",
    icon: "stop",
    method: "stop"
  })

  menu.push({
    text: "Reset",
    href: "reset.js",
    icon: "reset"
  })

  menu.push({
    text: "Update",
    href: "update.js",
    icon: "update"
  })

  if (info.local && info.local.url) {
    menu.push({
      text: "Open Web UI",
      href: "{{local.url}}",
      icon: "globe",
      target: "_blank"
    })
  }

  return menu
}