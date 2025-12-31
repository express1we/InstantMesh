module.exports = {
  run: [
    {
      method: "shell.run",
      params: {
        message: "rmdir /s /q env",
        path: "."
      }
    }
  ]
}