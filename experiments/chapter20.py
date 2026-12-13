"""第20章 复现实验。Python 3.9+，仅使用标准库。运行后将逐轨迹记录写入标准输出。"""
import csv
import math
import sys
from statistics import mean

G, DT = 10.0, 0.2

def exact(h, v, t):
    return h + v * t - 0.5 * G * t**2

def fit_correction(velocities, dt):
    """从两帧匀速外推的残差估计常量修正项。"""
    return mean(exact(5, v, dt) - 2 * 5 + exact(5, v, -dt) for v in velocities)

def rollout(h, v, steps, model, correction, delta_v=0.0, dt=DT):
    before, current = exact(h, v, -dt), h
    for k in range(1, steps + 1):
        target = exact(h, v + delta_v, k * dt)
        if target < 0:
            raise ValueError("轨迹已碰地，请提高初始高度或缩短预测视域。")
        if model == "copy":
            predicted = current
        else:
            predicted = 2 * current - before
            if model == "corrected":
                predicted += correction
            if k == 1:
                predicted += delta_v * dt
        yield k, target, predicted
        before, current = current, predicted

def run():
    train = (-4, -2, 2, 4)
    test = (-6, 6)
    correction = fit_correction(train, DT)
    close = lambda a, b: math.isclose(a, b, abs_tol=1e-10)
    assert close(correction, -0.4)
    rows = []
    for model, reference in [("copy", 1.48), ("linear", 0.16), ("corrected", 0.0)]:
        errors = []
        for v in test:
            k, target, predicted = next(rollout(5, v, 1, model, correction))
            errors.append((predicted - target)**2)
            rows.append(["one_step", model, v, 0, DT, k, target, predicted, predicted-target])
        assert close(mean(errors), reference)
        print(model, "MSE =", round(mean(errors), 6), file=sys.stderr)
    for model in ["linear", "corrected"]:
        base = {}
        for impulse in (0, 2):
            for k, target, predicted in rollout(30, 0, 10, model, correction, impulse):
                error = predicted - target
                assert close(error, 0.2*k*(k+1) if model == "linear" else 0)
                if impulse == 0:
                    base[k] = predicted
                else:
                    assert close(predicted - base[k], 0.4*k)
                rows.append(["branch", model, 0, impulse, DT, k, target, predicted, error])
    for label, b in [("original",correction), ("rescaled",-G*0.1**2)]:
        for k, target, predicted in rollout(30, 0, 10, "corrected", b, dt=0.1):
            error = predicted - target
            assert close(error, -0.15*k*(k+1) if label=="original" else 0)
            rows.append(["change_dt",label,0,0,0.1,k,target,predicted,error])
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow("test model v0 impulse dt step true_m predicted_m error_m".split())
    for row in rows:
        writer.writerow([round(x, 10) if isinstance(x, float) else x for x in row])

if __name__ == "__main__":
    run()
