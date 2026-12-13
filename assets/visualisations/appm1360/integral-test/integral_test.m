% integral_test.m
% Integral test picture for APPM 1360 (Calculus 2).
%
% Left panel   rectangles of height 1/n sit above y = 1/x, so the partial sum
%              is larger than ln(N+1), which grows without bound.
% Right panel  rectangles of height 1/n^2 sit below y = 1/x^2, so the partial
%              sum stays below 1 + int_1^inf dx/x^2 = 2.
%
% Run in MATLAB. It writes integral-test.svg next to this file.
% Shashwat Sharan, CU Boulder Applied Mathematics.

clear; close all;

% Colours matching shashwatsharan.github.io
paper  = [1 1 1];              % white, since print() exports on white
ink    = [ 27  27  27]/255;
muted  = [107 107 107]/255;
accent = [168  56  46]/255;   % matte red
blue   = [ 31  95 191]/255;

N = 10;                        % number of rectangles shown
x = linspace(0.6, N + 1.4, 600);

fig = figure('Color', paper, 'Units', 'pixels', 'Position', [100 100 1200 480]);

% ---------- left panel: sum 1/n diverges ----------
ax1 = subplot(1, 2, 1);
hold on;
fill([1, x(x >= 1 & x <= N+1), N+1], [0, 1./x(x >= 1 & x <= N+1), 0], ...
     muted, 'FaceAlpha', 0.18, 'EdgeColor', 'none');
for n = 1:N
    draw_box(n, 1/n, accent, ink, '-');
end
plot(x, 1./x, 'Color', ink, 'LineWidth', 2);
style_axes(ax1, paper, ink, N);
title('$\displaystyle\sum_{n=1}^{N}\frac{1}{n} \;>\; \int_1^{N+1}\frac{dx}{x} = \ln(N+1) \to \infty$', ...
      'Interpreter', 'latex', 'FontSize', 15, 'Color', ink);
text(5.2, 0.62, '$y = 1/x$', 'Interpreter', 'latex', 'FontSize', 15, 'Color', ink);
text(5.2, 0.48, 'rectangles lie above the curve', 'FontSize', 12, 'Color', muted);

% ---------- right panel: sum 1/n^2 converges ----------
ax2 = subplot(1, 2, 2);
hold on;
fill([1, x(x >= 1 & x <= N+1), N+1], [0, 1./x(x >= 1 & x <= N+1).^2, 0], ...
     muted, 'FaceAlpha', 0.18, 'EdgeColor', 'none');
draw_box(0, 1, blue, ink, '--');
for n = 2:N+1
    draw_box(n-1, 1/n^2, blue, ink, '-');
end
plot(x, 1./x.^2, 'Color', ink, 'LineWidth', 2);
style_axes(ax2, paper, ink, N);
title('$\displaystyle\sum_{n=1}^{N}\frac{1}{n^2} \;<\; 1 + \int_1^{\infty}\frac{dx}{x^2} = 2$', ...
      'Interpreter', 'latex', 'FontSize', 15, 'Color', ink);
text(5.2, 0.62, '$y = 1/x^2$', 'Interpreter', 'latex', 'FontSize', 15, 'Color', ink);
text(5.2, 0.48, 'rectangles lie below the curve', 'FontSize', 12, 'Color', muted);

% ---------- export ----------
here = fileparts(mfilename('fullpath'));
if isempty(here), here = pwd; end
print(fig, fullfile(here, 'integral-test.svg'), '-dsvg');

function draw_box(x0, h, colour, ink, style)
    % Unit-width rectangle on [x0, x0+1] of height h.
    patch([x0 x0+1 x0+1 x0], [0 0 h h], colour, 'FaceAlpha', 0.55, ...
          'EdgeColor', ink, 'LineWidth', 0.8, 'LineStyle', style);
end

function style_axes(ax, paper, ink, N)
    set(ax, 'Color', paper, 'XColor', ink, 'YColor', ink, 'FontSize', 12, ...
            'Box', 'off', 'TickDir', 'out', 'LineWidth', 1);
    xlim(ax, [0, N + 1.5]);
    ylim(ax, [0, 1.15]);
    xticks(ax, 1:N+1);
    yticks(ax, [0 0.5 1]);
    xlabel(ax, '$x$', 'Interpreter', 'latex', 'FontSize', 14);
end
