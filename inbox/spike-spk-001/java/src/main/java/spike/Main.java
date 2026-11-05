package spike;

import com.github.copilot.CopilotClient;
import com.github.copilot.generated.AssistantMessageEvent;
import com.github.copilot.rpc.CopilotClientOptions;
import com.github.copilot.rpc.MessageOptions;
import com.github.copilot.rpc.PermissionHandler;
import com.github.copilot.rpc.PermissionRequestResult;
import com.github.copilot.rpc.SessionConfig;

import java.util.List;
import java.util.Map;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.TimeUnit;

/**
 * spk-001 · Stage C: the Copilot SDK for Java drives a Copilot CLI on a vault worktree,
 * with the super agent of agf-method and the method's tool allow-list (shell(uv:*) and write),
 * never asking a person to approve a tool. Prints every permission request and the tools it rejects.
 *
 * args[0] = vault worktree, args[1] = path of the copilot CLI (optional), args[2] = cliUrl host:port (optional, external server)
 */
public class Main {
    static String cut(String s) {
        if (s == null) return "";
        String one = s.replace('\n', ' ');
        return one.length() > 300 ? one.substring(0, 300) + "…" : one;
    }

    public static void main(String[] args) throws Exception {
        String vault = args[0];
        String cliPath = args.length > 1 && !args[1].isBlank() ? args[1] : null;
        String cliUrl = args.length > 2 && !args[2].isBlank() ? args[2] : null;
        String token = System.getenv("COPILOT_GITHUB_TOKEN");

        var options = new CopilotClientOptions().setCwd(vault).setLogLevel("info");
        if (token != null) options.setGitHubToken(token);
        if (cliUrl != null) options.setCliUrl(cliUrl); else if (cliPath != null) options.setCliPath(cliPath);

        PermissionHandler allowList = (request, invocation) -> {
            String kind = request.getKind();
            Map<String, Object> data = request.getExtensionData();
            String command = data == null ? "" : String.valueOf(data.getOrDefault("fullCommandText", data.getOrDefault("command", "")));
            // read: the CLI's own file reads inside the worktree, auto-approved in CLI mode (stage A); write and shell(uv:*): the method's list
            boolean ok = "read".equals(kind) || "write".equals(kind) || ("shell".equals(kind) && command.trim().startsWith("uv "));
            System.out.printf("PERMISSION kind=%s managed=%s command=%s -> %s%n", kind, request.getManagedApprovalRequired(),
                    command.replace('\n', ' '), ok ? "approve" : "reject");
            if (!ok) System.out.println("PERMISSION data=" + data);
            return CompletableFuture.completedFuture(ok
                    ? PermissionRequestResult.approveOnce()
                    : PermissionRequestResult.reject("hors de la liste d'autorisations d'agf-studio (shell(uv:*), write)"));
        };

        try (var client = new CopilotClient(options)) {
            client.start().get(60, TimeUnit.SECONDS);
            System.out.println("STATUS " + client.getStatus().get(30, TimeUnit.SECONDS));
            System.out.println("AUTH " + client.getAuthStatus().get(30, TimeUnit.SECONDS));

            var config = new SessionConfig()
                    .setWorkingDirectory(vault)
                    .setModel("claude-haiku-4.5")
                    .setAgent("agf-super-agent")
                    .setAgentDirectories(List.of(vault + "/.github/agents"))
                    .setSkillDirectories(List.of(vault + "/.github/skills"))
                    .setOnPermissionRequest(allowList);
            try (var session = client.createSession(config).get(60, TimeUnit.SECONDS)) {
                System.out.println("SESSION " + session.getSessionId() + " workspace=" + session.getWorkspacePath());
                session.on(event -> {
                    String name = event.getClass().getSimpleName();
                    if (!name.startsWith("AssistantMessageDelta")) System.out.println("EVENT " + name);
                });
                session.on(AssistantMessageEvent.class, msg -> System.out.println("ASSISTANT " + msg.getData().content()));
                session.on(com.github.copilot.generated.ToolShellOutputEvent.class, e -> System.out.println("SHELL-OUT " + cut(e.getData().text())));
                session.on(com.github.copilot.generated.ToolExecutionCompleteEvent.class, e -> {
                    var d = e.getData();
                    String content = d.result() == null ? "" : d.result().content();
                    System.out.println("TOOL-DONE success=" + d.success() + " " + cut(content));
                });

                String prompt = "Headless run. Use the skill `agf-opportunity` for this request: « Le product owner d'agf-studio "
                        + "(équipe Agentic Factory) a demandé le 2026-10-21, à l'oral au coordinateur, de pouvoir exporter la liste "
                        + "des repositories liés d'un espace en CSV pour la partager par e-mail à son équipe. » "
                        + "Write the opportunity with the vault's scripts and end with the structured headless result.";
                session.sendAndWait(new MessageOptions().setPrompt(prompt), TimeUnit.MINUTES.toMillis(8)).get(9, TimeUnit.MINUTES);
                System.out.println("DONE");
            }
        }
    }
}
