module.exports = {
  run: [
    {
      method: "shell.run",
      params: {
        message: "git pull",
        path: "."
      }
    },
    {
      method: "script.start",
      params: {
        uri: "install.js"
      }
    }
  ]
}